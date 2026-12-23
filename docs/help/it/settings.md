---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: 849b22af0209212d
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede:

- **Account**: **I tuoi indirizzi** (quelli che corrispondono a te) e **Esci**, in alto. Se hai una Machine ospitata, trovi anche il piano, le fatture, i backup, Fleet, gli amici, l’accesso e i dati, con **Annulla il piano** ed **Elimina l’account** in fondo. Se la Machine è sul tuo computer ed è collegata al Network, trovi Fleet, il nome utente, gli amici e l’accesso, ognuno con un link che apre la relativa sezione del tuo account (accedi da lì), e **Elimina l’account** in fondo. Se non è ancora collegata: **Unisciti al Network**, in alto. Vedi [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione, e la versione in uso. Se non c’è la scheda Account, **Unisciti al Network** è in fondo.
- **Sicurezza**: Standard o Attenta. Vedi [Livelli di sicurezza](security-levels.md). Include anche **Accesso per l’assistenza**, quando è attivo: vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto quello che The Machine ha fatto per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: quali notifiche ricevi e dove, e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e il tuo stile di scrittura. Vedi [Scrittura](writing.md).
- **App**: le app di The Machine per il tuo telefono e computer, poi Claude, ChatGPT e le altre IA collegate, e cosa può fare ciascuna. Su un computer, elenca l’app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac, e indica quella per **Questo computer**. Vedi [L’app per dispositivi mobili](mobile-app.md), [L’app desktop](desktop-app.md) e [Collega altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). Include anche **Codex e Claude Code**: vedi [Passa a Claude Code o Codex](hand-to-agent.md). E **Ricerca per significato**, più sotto.

Le schede senza contenuti da mostrare sono nascoste.

## Generale

- **Lingua e area geografica**: **Area geografica** determina il formato di date, orari e numeri (24 ott o 24 ottobre). **Formato dell’ora** permette di scegliere il formato a 12 ore (2:05 PM) o a 24 ore (14:05). Le attività, Telegram, il riepilogo e i messaggi di Fleet seguono entrambe le impostazioni. Una Machine ospitata usa il fuso orario scelto al momento della registrazione.
- **Lingua**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. Viene impostata in base alla lingua del browser. La dashboard, la sezione Aiuto, le notifiche, Telegram, il riepilogo settimanale e le attività che la tua Machine scrive cambiano lingua non appena la selezioni. I testi precedenti restano invariati. I membri del team ricevono le domande di Fleet e Fleet di famiglia nella propria lingua, mentre le bozze per altre persone restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**. Da metà dicembre ai primi di gennaio, **Look delle feste** disattiva la neve e il cappello del robot.
- **Input vocale**: come le parole che dici diventano testo e la voce di Talk live. Vedi [Input vocale](voice-input.md) e [Conversazione dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto quello che la tua Machine sa, in un unico file cifrato da trasferire o conservare, e **Importa** per importare un file. Vedi [Sposta su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: quello che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando è disponibile una nuova versione su una Machine ospitata, **Aggiorna ora** la installa subito. L’operazione richiede qualche minuto e i tuoi dati restano al sicuro. **Codice sorgente** apre il codice della versione in uso.

Sul tuo computer, un’attività pianificata installa ogni nuova versione firmata su Linux, Windows e macOS. Se un aggiornamento non riesce o resta indietro di una settimana, ricevi una notifica sotto forma di attività. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole usate. Su una Machine ospitata, se ne occupa una piccola IA direttamente sulla Machine, senza inviare nulla altrove. È attiva con almeno 8 GB di memoria. Con 4 GB, attivala con l’interruttore. Usa circa mezzo gigabyte di memoria, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività cerca comunque i messaggi correlati, in base alle parole.

Sul tuo computer, è il blocco `embeddings` in `config.json`. Riavvia la Machine dopo ogni modifica.

## Su questa Machine

Quando la tua Machine è sul tuo computer, alcune operazioni si svolgono lì, in un terminale:

- Il file delle impostazioni, `config.json`: tutte le impostazioni in un unico posto. Riavvia la Machine dopo ogni modifica.
- `assistant connect`: aggiunge una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e mostra una correzione per ogni problema.

## I tuoi indirizzi

Tutti gli indirizzi che la Machine ha trovato per te: i tuoi account, gli alias Gmail o Outlook, il calendario, i profili Slack e Intercom. Le email e le riunioni provenienti da uno qualsiasi di questi indirizzi vengono considerate tue. **Rimuovi** quelli che non ti appartengono.

Un indirizzo condiviso, come info@ o un Google Group, non viene mai considerato tuo automaticamente. Gli indirizzi su cui la Machine ha dei dubbi sono in **Forse tuoi**. Scegli un’opzione:

- **Mio: rispondo solo io**: l’indirizzo viene considerato tuo. Le email ricevute possono diventare tue attività.
- **Del team: rispondono anche altri**: l’indirizzo non viene considerato tuo. Le email inviate solo a quell’indirizzo non generano attività né bozze per te. Continuano comunque ad arricchire il Graph.
- **Non è mio**: l’indirizzo non viene considerato tuo.

Scegli in base a chi risponde oggi. Una casella del team come support@ appartiene al team. Una come partnerships@ a cui rispondi solo tu è tua. Cambia l’impostazione quando iniziano a rispondere anche altre persone.

**Cambia** nella riga dell’indirizzo permette di modificarne l’impostazione in seguito. L’indirizzo con cui accedi resta sempre tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi sono considerati domini della tua azienda. Ne usi anche un altro, come acme.co oltre ad acme.com? Inseriscilo in **I domini della tua azienda** e premi **Aggiungi**.

Le persone con quegli indirizzi vengono considerate colleghe, mai clienti: le loro conversazioni non entrano nel Graph del team e non viene creata alcuna organizzazione. **Rimuovi** lo elimina. Non puoi aggiungere domini di email gratuite come gmail.com.

Un tuo alias Gmail può anche essere l’indirizzo **Da** di una bozza, se Gmail conferma che puoi inviare email da quell’indirizzo. Vedi [Gmail](gmail.md#what-it-can-send).
