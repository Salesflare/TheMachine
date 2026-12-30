---
title: Niente attività nuove
area: troubleshooting
summary: I controlli sono disattivati, in attesa o bloccati dal limite di utilizzo del tuo modello. Ecco come capirlo e cosa fare.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
Le attività arrivano dai controlli: la tua Machine esamina ciò che arriva entro circa 15 minuti.

## Hai appena creato l’account

Su una nuova Machine ospitata, i controlli si avviano da soli una volta collegati l’IA e la posta. In Attività, una barra di avanzamento mostra la prima occhiata, senza un conteggio finché non inizia la lettura. Quando è chiaro quanto tempo ci vorrà, compare una stima, ad esempio: «Prime attività tra circa 2 min.» Se manca un passaggio, **Serve il tuo intervento** lo indica, ad esempio con **Collega la posta**, insieme a un link per completarlo.

Durante la lettura, Attività mostra a che punto è arrivata («Letti 20 messaggi su 132. Lettura dei prossimi 40…»), alcune delle persone e organizzazioni che ha trovato e la prima attività non appena è pronta. Il numero indica quanti messaggi ha finito di leggere; la barra continua ad avanzare mentre legge i successivi. I nomi provengono dalla tua posta e li vedi solo tu.

Quando la prima occhiata non trova nulla per te, indica cosa ha letto e suggerisce i prossimi passi, ad esempio collegare un servizio da cui ricevi spesso email o chiedere cosa è cambiato questa settimana. Questo messaggio resta visibile fino alla prima attività, per un massimo di una settimana, e indica quanti messaggi ha letto finora.

Se nell’ultima settimana trovi meno di tre attività, la prima occhiata prosegue una sola volta con le email dell’ultimo mese. Ne legge fino a 40: domande a cui non hai mai risposto e bollette e prenotazioni con una data futura. Attività ti avvisa mentre le controlla. Per ogni attività trovata indica da quanto tempo è stata scritta. Se [Storico](history.md) è disattivata per una casella di posta, quella casella viene esclusa.

## I controlli sono disattivati

In cima ad Attività compare «I controlli sono disattivati, quindi le attività non sono ancora disponibili.» Su una Machine ospitata, premi **Attiva i controlli**. Sul tuo computer, esegui `./install.sh --activate`.

## Il limite del tuo modello

Per lasciare spazio alle tue chat, i controlli si mettono in pausa quando raggiungono circa il 65% del limite di 5 ore del tuo piano IA e il 90% del limite settimanale. Se hai un modello di riserva con un altro piano, i controlli non aspettano. Vedi [Modello](model.md).

Mentre i controlli sono in attesa, in cima alla dashboard compare fino a quando, ad esempio: "I controlli sono in attesa fino alle 07:15 per risparmiare la tua quota settimanale di ChatGPT." **Controlla ora** ne avvia comunque uno. In **Impostazioni**, **Modello** puoi vedere i tuoi limiti.

Non perdi nulla: i messaggi arrivati vengono controllati appena è possibile. Dopo una lunga attesa, vengono prima i messaggi recenti delle persone; ogni controllo dedica anche una parte ai più vecchi.

Finché non si è rimesso in pari, le nuove attività arrivano senza una bozza, così il tuo piano viene prima usato per i messaggi. Le bozze arrivano in seguito, mentre quelle urgenti non aspettano. Premi **Fallo** per riceverne una subito.

## Di notte

Dalle 00:00 alle 06:30, i controlli si mettono in pausa e i nuovi messaggi restano in attesa. Alle 06:30 vengono controllati tutti insieme, prima del riepilogo del mattino. In **Controlli** compare «In pausa per la notte, recupero alle 06:30». Usa l’app, scrivi in chat o tocca un’attività: i controlli ripartono e continuano finché non resti inattivo per un’ora. **Controlla ora** avvia subito un controllo.

## Un’esecuzione non è riuscita

In **Connessioni**, **Controlli**, **Esecuzioni recenti** mostra ogni esecuzione. Se una non riesce, viene riprovata automaticamente. Se l’IA smette di rispondere, ad esempio perché la sessione di accesso è scaduta, accedi di nuovo in **Impostazioni**, **Modello**: i controlli ripartono subito.

Se un’esecuzione si è fermata al raggiungimento del limite di utilizzo del tuo piano IA, compare **È stato raggiunto il limite di utilizzo dell’IA.** con l’orario in cui verrà rimosso. È una pausa, non un errore: i messaggi restano in attesa e verranno controllati dopo il ripristino del limite. Non viene inviata alcuna [segnalazione di errore](error-reports.md).

## Messi da parte

Quando un controllo rimanda un messaggio due volte, il messaggio viene messo da parte. In **Connessioni**, **Controlli** trovi il numero dei messaggi; **Messi da parte** li mostra.

Anche un messaggio che fa fallire ogni controllo mentre l’IA funziona viene messo da parte allo stesso modo, così il resto può essere controllato.

Un messaggio di una persona che ti scrive, di qualcuno che conosci o di un cliente viene controllato un’altra volta circa 3 giorni dopo il suo arrivo. Il nuovo controllo crea un’attività oppure lo chiude. Ciò che hai scartato o posticipato resta così.
