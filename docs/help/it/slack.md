---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Al momento della connessione legge gli ultimi 7 giorni, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di sua iniziativa. Legge un canale poco attivo circa una volta al giorno; quando un’attività ha bisogno degli ultimi messaggi, The Machine li legge subito.

In seguito arrivano anche circa un anno di messaggi meno recenti, come [cronologia](history.md), un po’ alla volta.

Slack non segnala quando un messaggio meno recente riceve una nuova risposta. The Machine continua a seguire per 30 giorni i thread che conosce e individua le prime risposte ai messaggi dell’ultima settimana. Le risposte successive vengono mostrate solo se sono state inviate anche nel canale.

Un messaggio inoltrato include il nome di chi l’ha scritto, un post di un’app include il suo contenuto e un file condiviso include il suo nome. Il file in sé non viene letto.

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Chi non ha più un account Slack viene indicato come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline) o da un’attività, apri una conversazione Slack e scrivi nel campo in basso. Il campo indica se stai scrivendo in un thread (**Rispondi nel thread**) o a tutte le persone nella conversazione (**Messaggio** e il nome della persona o del canale).

Le risposte in un thread appaiono sotto il messaggio a cui rispondono, lungo una linea. In un canale vedi quante sono, per esempio **3 risposte**; seleziona il numero per leggerle. Un messaggio meno recente che ha ricevuto una nuova risposta appare nel punto in cui è arrivata quella risposta. Una risposta inviata anche nel canale appare una sola volta, insieme al thread a cui risponde.

Quando apri una risposta in un thread, la tua risposta viene inserita in quel thread. Da un’attività, una risposta in un canale o in un messaggio diretto di gruppo inizia sempre nel thread del messaggio. Seleziona **×** per scrivere invece nella conversazione.

Per rispondere a un altro messaggio nel suo thread, passaci sopra con il mouse e scegli **Rispondi nel thread** oppure, sul telefono, tocca il messaggio. Il messaggio a cui rispondi viene evidenziato con un contorno e il testo che hai scritto viene mantenuto.

Il messaggio non viene inviato finché non premi **Invia**. In un canale o in un messaggio diretto di gruppo, Invio aggiunge una nuova riga. Digitare `@name` non invia una notifica a nessuno. Digitare `@channel`, `@here` o `@everyone` mostra un avviso prima dell’invio. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. La risposta al messaggio Slack da cui è nata un’attività viene inserita nella conversazione di quel messaggio. La bozza mostra **Nel thread** e aspetta la tua approvazione.

Le reazioni di Slack appaiono sul messaggio come emoji. Con **Accedi con Slack**, puoi aggiungere o rimuovere le tue reazioni dalla dashboard: vengono inviate solo quando le selezioni. Se hai effettuato l’accesso prima dell’aggiunta delle reazioni, non vedrai il pulsante per reagire. Nella scheda Slack trovi **Riconnetti per aggiungere le reazioni**; riconnettiti quando vuoi usarle. Slack non può inviare reazioni se è stato collegato tramite una chiave API Maton.

Le emoji personalizzate del tuo spazio di lavoro, come `:party-blob:`, appaiono come immagini in Chat, nella Posta in arrivo, nei messaggi che apri e anche come reazioni. Quando colleghi Slack, vengono importate anche queste emoji. Nelle ricerche e nel testo copiato appare sempre il loro nome.

Se hai collegato Slack in precedenza, la prima volta che apri un messaggio con un’emoji personalizzata ti verrà chiesto **Vuoi mostrare le emoji personalizzate del tuo spazio di lavoro?** Seleziona **Consenti** e autorizza l’accesso in Slack: tornerai al messaggio e vedrai le immagini. La richiesta compare una sola volta. Se selezioni **No**, in **Connessioni**, nella sezione Slack, trovi comunque **Consenti le emoji**. Senza questa autorizzazione vedrai i nomi delle emoji, ma tutto il resto continuerà a funzionare allo stesso modo.

## The Machine in Slack

Se è disponibile per il tuo team, menziona The Machine o scrivile su Slack e risponderà la tua Machine. In **Connessioni**, **Chat**, **The Machine in Slack** trovi gli spazi di lavoro in cui è presente. Il proprietario o un amministratore di una Fleet di lavoro può selezionare **Aggiungi a Slack**, poi **Consenti** nella pagina di Slack. La funzione è in fase di test e disponibile per alcuni team.

Se la riga indica che non può ancora leggere i file, seleziona **Consentire l’accesso ai file**. Se indica che non può ancora vedere le reazioni, seleziona **Consenti l’accesso alle reazioni**. Tutto il resto funziona anche senza queste autorizzazioni.

Puoi chiederle quello che chiederesti a Claude o ChatGPT con The Machine collegata: quali attività hai da fare, cosa c’è in programma oggi, cosa ha scritto una persona oppure di posticipare, rinominare o completare un’attività. Usa gli stessi strumenti di Claude e ChatGPT, sulla tua Machine. Le attività che scrivono o inviano qualcosa diventano attività da fare e nulla viene inviato senza la tua conferma. A un saluto, un grazie o **aiuto** risponde subito.

Nei messaggi diretti, la tua Machine può reagire a ciò che scrivi invece di rispondere, per esempio con un cuore quando la ringrazi. La funzione è in fase di test ed è disponibile per alcune persone. Se il tuo team lo consente, vede anche le reazioni che aggiungi ai suoi messaggi, quindi un 👍 può essere la tua risposta. Ignora tutte le altre reazioni. Scopri di più: [Reagire con un’emoji](main-chat.md#react-with-an-emoji).

Esempi e dettagli su come risponde in un canale: [Fai domande a The Machine su Slack e Telegram](ask-in-chat.md).

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini o elimini la Machine. Un messaggio dell’ultima settimana eliminato in Slack viene eliminato anche qui, di solito entro un giorno. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi dati Slack. The Machine usa l’IA, che può sbagliare, quindi non viene inviato nulla senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collegare Slack

1. Vai in **Connessioni**, **Chat**, **Slack**, poi seleziona **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, prima abbinalo al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: la conversazione con un nuovo messaggio viene letta subito dopo, in genere entro pochi minuti. Slack permette alle app di leggere circa una conversazione al minuto, quindi gli altri messaggi vengono caricati nell’arco di qualche ora.

Una connessione Maton già esistente continua a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso spazio di lavoro per conservare la cronologia e le impostazioni.

## Rimuovere la connessione

- Dalla dashboard: vai in **Connessioni**, apri Slack, seleziona **Dettagli** e poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Disinstallare Slack

Se hai effettuato l’accesso con Slack: apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo; i contenuti già importati restano. Se usi Maton: rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Anche un amministratore Slack può rimuovere entrambe le app dallo spazio di lavoro, dalla sezione Gestisci app.
