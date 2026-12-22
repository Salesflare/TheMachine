---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai detto di sì.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come in una chiamata. The Machine ti risponde a voce. Puoi interromperla parlando.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come fatto», «posticipa a domani alle 9» o «non serve» e lo farà. Per annullare l’azione, di’ «no, non quello» subito dopo. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non vengono inclusi nella trascrizione.

La barra contiene **Silenzia** e **Fine**. Di’ «ciao» e la conversazione termina da sola. Una conversazione dura fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Per continuare, avviane un’altra.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu su telefono. The Machine ti dice quante attività sono in attesa e passa una alla volta a quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività corrente è in alto, insieme alla sua bozza e a **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Durante una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il punto in cui eri.

Quando ripulisci spam o newsletter, nomina brevemente ogni email e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Ripete le tue scelte e le salva solo dopo un sì esplicito, ad esempio toccando **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può fare a voce, ad esempio Mantieni o Annulla per un abbonamento, l’accesso o una bozza da copiare, ti dice che devi usare lo schermo e passa oltre. Puoi comunque segnare un’attività come fatta o posticiparla.

Chiedile informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cerca e te le mostra. Può leggere i messaggi subito prima e dopo un altro messaggio, oppure elencarli indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, incluse quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, la inoltra alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti con te. Chiedi «cosa avevo deciso sulla riunione fuori sede?» e ti dirà cosa avevi deciso e quando. Solo la funzione Parla nella barra laterale può farlo.

Nel frattempo puoi usare altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando l’app non è più sullo schermo.

## Sull’orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente da tenere premuto sull’orologio, dopo le [risposte istantanee](wear-os.md#instant-answers), avviano la funzione Parla completa della barra laterale. Passa una alla volta alle attività in **Per te** e gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quella.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. La sessione dal vivo si svolge nell’app del telefono associato. Se il telefono non è collegato, l’orologio mostra **Telefono non connesso** e non avvia la sessione.

Parlare dall’orologio non conta come aver visualizzato una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue esattamente le stesse regole: le bozze vengono lette per intero, con tutti i destinatari in Cc e Ccn, l’oggetto, i file e il testo. Serve un sì esplicito. Il conto alla rovescia di **Annulla** compare sullo schermo dell’orologio e funziona anche a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Fine** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando dici «ciao». Scopri di più nell’articolo [App per smartwatch Wear OS](wear-os.md).

## Chiedi quello che ti serve e invia dopo aver detto sì

Chiedi qualcosa, ad esempio «scrivi una risposta per dire che giovedì va bene», e The Machine lo invia alla chat dell’attività come se l’avessi scritto tu. La chat segue le sue normali regole.

La chat può anche cercare informazioni, ad esempio gli orari di apertura di un negozio. Ti mostra che sta cercando e tu puoi continuare a parlare. Quando ha trovato la risposta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando a chi è destinata, tutti i destinatari in Cc e Ccn, l’oggetto, gli eventuali file e il testo, e ti chiede, ad esempio: «Invio questa risposta a Sam via email?». Puoi avere il telefono in tasca. Di’ un sì esplicito, ad esempio «sì, inviala», e la bozza viene inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un destinatario in Cc o Ccn, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Le bozze troppo lunghe da leggere ad alta voce, oltre 4.000 caratteri o con più di 20 destinatari, restano in attesa sullo schermo. Una domanda a cui non rispondi entro 3 minuti scade.
- Se la risposta non è un sì esplicito, non viene inviato nulla.
- Se hai già visto o ascoltato una bozza, non la legge di nuovo. Ti chiede solo, ad esempio: «La invio a Pat?».
- Di’ «invia tutte quelle pronte» e nominerà tutti i destinatari in un’unica domanda. Basta un sì per inviarle tutte.
- Dopo il sì, Parla mostra **Annulla** con un conto alla rovescia. Toccala oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato.» e l’attività mostra **Inviato a** quella persona, con l’orario. Se l’invio non riesce, Parla ti spiega perché. Puoi chiedere «è stato inviato?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** in un briefing di riunione, una funzione in anteprima disattivata per impostazione predefinita, fa esercitare con un interlocutore simulato. Non conserva nulla e non può cercare informazioni né inviare contenuti ([Calendario](calendar.md)).

## Cosa serve

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Se OpenAI non è disponibile, l’icona dell’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudila e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **Parla ha impiegato troppo tempo ad avviarsi** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avvia di nuovo la conversazione. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
