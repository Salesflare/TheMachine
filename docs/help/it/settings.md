---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede:

- **Account**: **I tuoi indirizzi** (quelli considerati tuoi) e **Esci**, in alto. Se usi una Machine ospitata, trovi anche il piano, le fatture, Fleet, gli amici, l’accesso e i dati, con **Annulla il piano** ed **Elimina l’account** in fondo. Se usi una Machine sul tuo computer, abbinata al Network, trovi Fleet, il nome utente, gli amici e l’accesso. Ognuno ha un link che apre quella sezione del tuo account, dove puoi accedere. In fondo trovi **Elimina l’account**. Se non hai ancora abbinato la Machine, trovi **Unisciti al Network** in alto. Vedi [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione e la versione in uso. Se non c’è la scheda Account, **Unisciti al Network** è in fondo.
- **Sicurezza**: Standard o Attenta. Vedi [Livelli di sicurezza](security-levels.md). Se è attivo, trovi anche **Accesso per l’assistenza**. Vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto quello che The Machine ha fatto per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: dove ricevi le notifiche e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e stile di scrittura. Vedi [Scrittura](writing.md).
- **Skill**: le guide che la tua Machine segue. Vedi [Skill](skills.md).
- **App**: le app di The Machine per telefono e computer, poi Claude, ChatGPT e le altre IA a cui hai effettuato la connessione, e le azioni consentite a ciascuna. Sul computer trovi l’app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac. È indicata anche quella per **Questo computer**. Vedi [L’app mobile](mobile-app.md), [L’app desktop](desktop-app.md) e [Connetti altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). Trovi anche **Codex e Claude Code**. Vedi [Passa a Claude Code o Codex](hand-to-agent.md). E, più sotto, **Ricerca per significato**.

Le schede senza contenuti sono nascoste.

## Generale

- **Lingua e area geografica**: **Area geografica** determina il formato di date, orari e numeri (24 ott o 24 ott). **Formato dell’ora** permette di scegliere tra 12 ore (2:05 PM) e 24 ore (14:05). Attività, Telegram, il riepilogo e i messaggi Fleet seguono entrambe le impostazioni. La Machine ospitata usa il fuso orario scelto al momento della registrazione.
- **Lingua**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. La lingua iniziale dipende da quella del browser. La dashboard, la Guida, le notifiche, Telegram, il riepilogo settimanale e le attività che la tua Machine scrive cambiano lingua appena selezioni una nuova opzione. I testi precedenti non cambiano. Le domande di Fleet e Fleet di famiglia vengono mostrate ai membri del team nella loro lingua, mentre le bozze per altre persone restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**.
- **Input vocale**: come le parole che pronunci diventano testo e quale voce usa Talk live. Vedi [Input vocale](voice-input.md) e [Parla dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto quello che la tua Machine sa, in un unico file cifrato, per trasferirlo o conservarlo. Usa **Importa** per importare un file. Vedi [Sposta su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: ciò che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando una versione più recente è pronta su una Machine ospitata, **Aggiorna ora** la installa subito. L’operazione richiede qualche minuto e i tuoi dati restano al sicuro.

Sul tuo computer, un’attività pianificata installa ogni nuova versione firmata su Linux, Windows e macOS. Se un aggiornamento non riesce o è in ritardo di una settimana, ricevi una notifica come attività. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole usate. Su una Machine ospitata, se ne occupa una piccola IA installata sulla Machine stessa, senza inviare dati altrove. La funzione è attiva da 8 GB di memoria. Con 4 GB, attivala con l’apposito interruttore. Usa circa mezzo gigabyte di memoria, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività cerca comunque i messaggi correlati in base alle parole.

Sul tuo computer, si trova nel blocco `embeddings` di `config.json`. Riavvia la Machine dopo ogni modifica.

## Sulla Machine

Quando la tua Machine è sul tuo computer, alcune operazioni vengono eseguite lì, in un terminale:

- Il file delle impostazioni, `config.json`: contiene tutte le impostazioni in un unico posto. Riavvia la Machine dopo ogni modifica.
- `assistant connect`: aggiunge una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e mostra una correzione per ogni problema.

## I tuoi indirizzi

Tutti gli indirizzi che la Machine ha trovato e che potrebbero essere tuoi: i tuoi account, gli alias Gmail o Outlook, il calendario e i profili Slack e Intercom. Le email e le riunioni provenienti da questi indirizzi vengono considerate tue. Se un indirizzo non è tuo, seleziona **Rimuovi**.

Un indirizzo condiviso, come info@ o un Google Group, non viene mai considerato tuo automaticamente. Se la Machine non è sicura, l’indirizzo compare in **Forse tuoi**. Scegli una di queste opzioni:

- **Mio: rispondo solo io**: l’indirizzo viene considerato tuo. Le email ricevute possono diventare attività.
- **Del team: rispondono anche altri**: l’indirizzo non viene considerato tuo. Le email inviate solo a questo indirizzo non creano attività né bozze per te. Continuano comunque a contribuire al Graph.
- **Non è mio**: l’indirizzo non viene considerato tuo.

Scegli in base a chi risponde oggi. Una casella del team come support@ appartiene al team. Un indirizzo come partnerships@ a cui rispondi solo tu è tuo. Cambia opzione quando iniziano a rispondere anche altre persone.

Seleziona **Cambia** sulla riga dell’indirizzo per modificare l’opzione in seguito. L’indirizzo che usi per accedere è sempre considerato tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi vengono considerati domini della tua azienda. Ne usi anche un altro, come acme.co oltre ad acme.com? Inseriscilo in **I domini della tua azienda** e premi **Aggiungi**.

Da quel momento, le persone che usano questi domini vengono considerate colleghe, non clienti: le loro conversazioni non compaiono nel Graph del team e non viene creata un’organizzazione per loro. Seleziona **Rimuovi** per togliere un dominio. Non puoi aggiungere domini di email gratuite come gmail.com.

Se Gmail conferma che puoi inviare email da un tuo alias, puoi usarlo anche nel campo **Da** di una bozza. Vedi [Gmail](gmail.md#what-it-can-send).
