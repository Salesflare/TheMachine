---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che dici di sì.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando accanto alla casella del messaggio compaiono il microfono e **×**, parla come durante una chiamata. The Machine risponde a voce. Parlale mentre sta parlando per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come completata», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, di’ «no, non quello» subito dopo. «Domani» significa domani, anche se è un fine settimana, e The Machine ti dice in quale giorno riapparirà l’attività. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Riconosce la lingua dell’app, quelle indicate dal browser e quelle in cui scrivi i messaggi, fino a un massimo di tre. Su una Machine ospitata con la voce più recente, parla in una sola lingua: quella impostata in **Input vocale** oppure quella dell’app. Chiedile di usare un’altra lingua e passerà a quella. Tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

Mentre cerca qualcosa, una piccola etichetta sotto il robot mostra cosa sta facendo, per esempio «Ricerca nei tuoi messaggi». Scompare quando arriva la risposta. La stessa etichetta indica quando si sta connettendo, quando aspetta il tuo sì e quando il tempo sta per scadere.

Anche il robot lo mostra. Ascolta mentre parli, parla quando The Machine risponde e legge o riflette mentre cerca qualcosa. Fa il pollice in su quando ha sentito il tuo sì, tiene in mano una chiave inglese mentre lavora a un’attività che le hai chiesto di svolgere e alza una spunta quando l’attività è completata. Resta immobile se il tuo dispositivo richiede di ridurre i movimenti.

Accanto alla casella del messaggio, il microfono silenzia l’audio e **×** termina la conversazione. Se termini la conversazione mentre sta ancora cercando qualcosa con il tuo piano ChatGPT, la risposta arriva nella chat per iscritto. Salutala e terminerà da sola. Una conversazione dura fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Riavviala per continuare.

## Parla di tutte le tue attività

Apri [Chat](main-chat.md#talk-with-it) dal menu e tocca l’onda nella casella del messaggio. The Machine ti dice quante attività hai in attesa e affronta una alla volta quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata **In preparazione…** è pronta.

Quello che dite appare in **Chat** e resta lì. L’attività di cui state parlando appare come una scheda, con la sua bozza.

Chiedile di leggere una bozza, modificarla, posticipare un’attività, segnarla come completata o passare alla successiva. La chat dell’attività indica solo che ne avete parlato. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività a…» per aggiungerne una senza perdere il filo.

Quando riordina spam o newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» o «salta» per lasciarla com’è. Riepiloga le tue scelte e le salva solo dopo un sì esplicito, come fa **Salva le scelte**. L’attività non cambia prima di quel momento.

Se un passaggio non può essere completato a voce, per esempio scegliere Tieni o Annulla per un abbonamento, accedere o copiare una bozza, ti dice che devi farlo sullo schermo e passa oltre. Puoi comunque segnare l’attività come completata o posticiparla.

Chiedile di una persona, un’organizzazione, un progetto, una riunione o una promessa: cercherà le informazioni e te le mostrerà. Può leggere i messaggi ricevuti subito prima e dopo un messaggio, oppure elencare i messaggi in base a chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per tutto il resto, inoltra la domanda alla chat di una nuova attività e ti dice la risposta.

Se la risposta riguarda una delle tue attività, si apre quell’attività. Puoi cambiare lingua in qualsiasi momento con una frase completa.

Ricorda le conversazioni precedenti. Chiedi «che cosa avevo deciso per la trasferta?» e ti dirà cosa hai deciso e quando. Solo **Parla** in **Chat** lo fa.

Nel frattempo puoi aprire altre pagine: la barra resta in fondo e **Chat** ti riporta alla conversazione. Può durare fino a 30 minuti. Sui computer e su Android continua in background. Su iPhone si interrompe quando l’app non è più in primo piano.

Se ricarichi o chiudi la pagina, Parla termina. Se la conversazione è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS abbinato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante assistente dell’orologio, tenuto premuto, avviano la stessa conversazione: affronta le attività in **Per te** una alla volta, gestisce le bozze, cerca informazioni, ricorda le conversazioni precedenti e risponde a «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quella. [Scopri di più sulle risposte immediate](wear-os.md#instant-answers).

L’audio usa il microfono e l’altoparlante dell’orologio, oppure gli auricolari Bluetooth connessi, se presenti. La sessione dal vivo viene eseguita nell’app del telefono associato. Se il telefono non è connesso, sull’orologio appare **Telefono non connesso** e la conversazione non si avvia.

Parlare sull’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue esattamente le stesse regole: le bozze vengono lette per intero, inclusi tutti i Cc, Bcc, gli oggetti, i file e i testi. Serve un sì esplicito. Il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e si può usare anche a voce. Le bozze troppo lunghe aspettano sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando saluti. Scopri di più nell’[App per smartwatch Wear OS](wear-os.md).

## Chiedi qualcosa e invia dopo aver confermato

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine invierà la richiesta alla chat dell’attività come se l’avessi digitata. La chat seguirà le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, chiediglielo. The Machine la legge ad alta voce, specificando i destinatari, tutti i Cc e Bcc, l’oggetto, gli eventuali file e il testo, poi ti chiede, per esempio: «Vuoi inviare questa risposta a Sam via email?». Puoi farlo anche con il telefono in tasca. Di’ chiaramente di sì, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se omette una persona, un Cc o Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Le bozze troppo lunghe da leggere ad alta voce, oltre 4.000 caratteri o con più di 20 persone, restano in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Senza un sì esplicito non invia nulla. Il sì deve rispondere alla domanda sull’invio, oppure sull’evento o sul ticket. Un sì a «Vuoi che te la legga di nuovo?» non fa nulla.
- Se hai già visto o sentito una bozza, non la legge di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività: aggiungere eventi, invitare persone o modificare un ticket Linear. Parla ti dice cosa succederà e un solo sì può confermare più azioni.
- «Che cosa ho inviato?» fa rileggere il messaggio inviato.
- Alcune operazioni richiedono lo schermo: l’ultimo passaggio su un sito, come inviare un modulo, prenotare, pagare o accettare le condizioni, accedere o passare il lavoro a un collega. Parla te lo dice e il pulsante si trova sulla scheda dell’attività. Chiedi perché e te lo spiegherà.
- Per invitare persone con una nota più lunga o aggiungere più di sei eventi alla volta, prima devi controllare lo schermo. Poi basta un sì.
- Gli eventi e i ticket possono essere gestiti a voce con la voce più recente. Se un evento si svolge in un luogo con un fuso orario diverso, resta in attesa sullo schermo. Per gli altri eventi, gli orari vengono indicati nel tuo fuso.
- Per un evento o un ticket, fa una sola domanda breve: cosa, quando e chi. Di’ sì appena hai capito di cosa si tratta, con parole tue. Se manca ancora un’informazione, per esempio un secondo ospite, ti chiede solo quella. «Sì, ma fino all’una» lo modifica prima. Se non riesce a recepire il sì per due volte, ti dice quale pulsante premere e apre la schermata giusta.
- Di’ «invia tutte quelle pronte» e nominerà tutti i destinatari in un’unica domanda. Un sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla», «aspetta» o «non inviarlo». In caso di dubbio, annulla. Quando è certo che l’invio è stato annullato, dice «Annullato»; se è troppo tardi, te lo dice.
- Se la chiamata termina prima che Parla sappia se un’azione è stata inviata, te lo dice. Lo stato è visibile nell’attività.
- Dopo l’invio, Parla dice «Inviato» e nell’attività appare **Inviato a** seguito dalla persona e dall’ora. Se l’invio non è riuscito, Parla ti dice perché. Chiedi «è stato inviato?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. Le voci di ChatGPT, come Cove, sono disponibili solo con [Parla con il tuo piano ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

## Una trascrizione nella chat

Tutto ciò che viene detto appare nella chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

## Requisiti

Su una Machine ospitata da noi, Parla dal vivo funziona con qualsiasi IA e include 60 minuti al mese.

- Al primo utilizzo, ti chiede se può inviare la tua voce a Microsoft Azure.
- In **Impostazioni**, **Generale**, **Input vocale** puoi vedere quanti minuti restano. Parla ti avvisa quando ne restano 10.
- I minuti si rinnovano il giorno 1. Fino ad allora, puoi comunque usare il microfono in una chat.
- Se usi una tua chiave API OpenAI, una volta esauriti i minuti inclusi Parla continua a usare la tua chiave. OpenAI addebita il costo al minuto e la barra te lo indica.

Sul tuo computer, la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI addebita il costo al minuto e la barra te lo indica. Se sono disponibili entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Se OpenAI non è disponibile, l’icona a forma d’onda non appare. Dopo un riavvio o un nuovo accesso, potrebbe volerci un minuto o due prima che ricompaia. L’audio passa direttamente dal browser a OpenAI, oppure a Microsoft Azure per i minuti inclusi.

## Parla con il tuo piano ChatGPT

Sul tuo computer, la voce in [Chat](main-chat.md#talk-with-it) può usare il tuo piano ChatGPT a pagamento tramite Codex di OpenAI, senza costi al minuto.

1. Tocca l’onda. La prima volta, premi **Scarica** (circa 100 MB).
2. Premi **Inizia a parlare** oppure **Apri ChatGPT** se non hai ancora effettuato l’accesso a Codex.

Usa la voce che hai scelto in ChatGPT, per esempio Cove. Per cambiarla, apri ChatGPT e vai nelle impostazioni, alla voce Voce. La prossima conversazione userà la nuova voce. Le risposte richiedono qualche secondo in più rispetto a quelle con una chiave OpenAI. Quando il piano non ha più minuti disponibili per parlare, te lo dice. Puoi continuare a scrivere.

## Parla nell’app Claude

Hai solo Claude? Parla nell’app Claude con The Machine collegata: vedi [Parla con la tua Machine nell’app Claude](ai-connections.md#talk-to-it-in-the-claude-app).

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e Sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI, poi riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla si è interrotta da sola**: il servizio vocale ha terminato la chiamata. A volte succede con parole innocue. Di solito Parla riprende dopo un momento dalla stessa attività e la bozza che stava leggendo resta sullo schermo, pronta per l’invio. Se non può continuare, senti due brevi note e Parla ti dice se è stato inviato qualcosa. Riavvia Parla per continuare.
- **Per parlare serve un piano ChatGPT a pagamento**: OpenAI non offre questa voce con il piano gratuito. Puoi continuare a scrivere.
- **Al momento non è possibile parlare tramite Codex**: OpenAI potrebbe aver cambiato qualcosa. Puoi continuare a scrivere. Un aggiornamento di The Machine potrebbe ripristinare la funzione.
- **Parla dal vivo ha perso la connessione**: riavvialo. Quello che è stato detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
