---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che hai dato l’ok.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e consenti l’accesso al microfono, se richiesto. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine ti risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare le tue altre attività. Di’: «Segna come fatto», «Posticipala a domani alle 9» o «Non serve» e lo farà. Per annullare, di’ «No, non quella» subito dopo. Gli orari seguono il fuso orario delle [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue elencate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra mostra **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti; nell’ultimo minuto compare un conto alla rovescia. Avviane un’altra per continuare.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale (sul telefono, nel menu). The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata come **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività in corso è in alto, insieme alla bozza e a **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Ti segnala le nuove attività durante una pausa. Di’ «Aggiungi un’attività per...» per aggiungerne una senza perdere il segno.

Quando ripulisci spam o newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «Tutto spam», «Tieni la seconda» o «Salta» per lasciarla com’è. Ti ripete le scelte e le salva solo dopo un sì chiaro, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se non può eseguire un’azione a voce, per esempio **Mantieni** o **Annulla** per gli abbonamenti, l’accesso o una bozza da copiare, ti dice che va fatta sullo schermo e passa oltre. Puoi comunque segnare un’attività come fatta o posticiparla.

Chiedi informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cerca e te le mostra. Può leggere i messaggi arrivati prima e dopo un messaggio, oppure elencarli per mittente e ora. Può anche scartare, rinominare o riaprire le attività, incluse quelle in **Fatte / scartate**. Per tutto il resto, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedi «Che cosa avevo deciso per il ritiro?» e ti risponde, dicendoti anche quando l’avevi detto. Questa funzione è disponibile solo con Parla nella barra laterale.

Nel frattempo puoi aprire altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando esci dall’app.

## Sull’orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente che si attiva tenendolo premuto (dopo le [risposte immediate](wear-os.md#instant-answers)) avviano la versione completa di Parla della barra laterale. Passa in rassegna **Per te** una alla volta, gestisce bozze, ricerche, conversazioni precedenti, «Fallo» e «Segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quella.

L’audio usa il microfono e l’altoparlante dell’orologio oppure gli auricolari Bluetooth collegati, se presenti. La sessione dal vivo viene eseguita nell’app del telefono associato. Se il telefono non è collegato, sull’orologio compare **Telefono non collegato** e la sessione non si avvia.

Parlare dall’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue le stesse identiche regole: le bozze vengono lette per intero, con ogni Cc, Bcc, oggetto, file e testo; serve un sì chiaro; **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce; le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività in corso, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando saluti. Scopri di più nell’articolo [App per orologio Wear OS](wear-os.md).

## Fai una richiesta e invia dopo aver dato l’ok

Chiedi qualcosa, per esempio «Scrivi una risposta per dire che giovedì va bene», e The Machine invia la richiesta alla chat dell’attività, come se l’avessi scritta tu. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta cercando e puoi continuare a parlare. Quando trova la risposta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando il destinatario, ogni Cc e Bcc, l’oggetto, gli eventuali file e il testo, poi ti chiede, per esempio: «Invio questa risposta a Sam via email?». Puoi tenere il telefono in tasca. Di’ un sì chiaro, come «Sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un Cc o Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se lo tralascia due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e te lo chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce, oltre 4.000 caratteri o con più di 20 persone, resta in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Senza un sì chiaro, non viene inviato nulla.
- Se hai già visto o sentito una bozza, non la rilegge. Ti chiede solo, per esempio: «La invio a Pat?».
- Di’ «Invia tutte quelle pronte» e nominerà tutti in un’unica domanda. Con un sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «Annulla» o «Aspetta».
- Una volta inviata, Parla dice «Inviato» e l’attività mostra **Inviato a** quella persona, con l’ora. Se l’invio non riesce, Parla ti dice perché. Puoi chiedere «È stata inviata?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «Fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «Segnala un bug» per inviare una segnalazione di bug, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una nota nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, per poterlo rileggere in seguito.

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI la addebita al minuto e la barra lo indica. Se sono disponibili entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Senza OpenAI, l’icona a forma d’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Non è stato possibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Non è stato possibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **Parla ha impiegato troppo tempo ad avviarsi** oppure **l’IA sulla tua Machine non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavvialo. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
