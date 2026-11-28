---
title: Livelli di sicurezza
area: security
summary: Un’unica opzione imposta le tue preferenze di sicurezza e privacy: Standard o Prudente. L’amministratore di una Fleet di lavoro sceglie il livello per tutta la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Due livelli

Apri **Impostazioni**, poi **Sicurezza**.

- **Standard**: le impostazioni predefinite di oggi. Non cambia nulla.
- **Prudente**: impostazioni più restrittive, per quando vuoi avere meno informazioni sul telefono e conservarne meno.

Un livello è un punto di partenza. Se poi modifichi un’impostazione, il livello diventa **Personalizzato**. Scegli di nuovo un livello per ripristinare le impostazioni.

## Cosa cambia per te con Prudente

- **Testo nelle notifiche** disattivato: una notifica dice «Nuova attività» o «Pronta», non mostra il testo dell’attività.
- **Proponi di salvare gli accessi** disattivato. Gli accessi salvati restano finché non tocchi **Dimentica tutti gli accessi salvati**.
- **Cerca i contatti di lavoro**, **Proponi di condividere apprendimenti** e **Condividi cosa si chiede all’aiuto** disattivati.
- **Controlla quali dei miei contatti hanno una Machine** e **Lascia che mi trovi chi ha la mia email** disattivati.
- **Mantieni i dettagli di Fallo** disattivato: vengono conservati per 30 giorni, non fino a quando li elimini.
- **Cosa possono chiedere altre Machine alla mia** impostato su **Disattivata**: niente pianificazione con altre Machine. Scopri di più in [Amici e Network](friends.md#scheduling-with-other-machines).
- In una famiglia, gli orari in cui sei disponibile o occupato richiedono prima la tua conferma. Con gli amici, il contesto della riunione viene rifiutato.

## Il livello di una Fleet di lavoro

Il proprietario della Fleet o un amministratore lo sceglie nelle impostazioni della Fleet: vai in **Impostazioni** › **Account** e tocca **Fleet**. Tutti i membri della Fleet vedono il livello. Quando è Prudente:

- Le risposte ai colleghi aspettano la tua approvazione, non includono nomi e riguardano solo le persone dei tuoi account di lavoro.
- Anche le presentazioni e i passaggi aspettano la tua approvazione.
- Il Graph del team condivide le email dei clienti senza i relativi allegati.
- Le notifiche delle attività di lavoro non mostrano il testo.
- I contatti di lavoro non vengono cercati.
- La tua Machine non controlla i tuoi contatti sul Network né permette di trovarti tramite email, a meno che tu non abbia attivato tu queste opzioni.
- Tutti devono accedere di nuovo ogni 7 giorni.
- Un link di invito funziona solo per l’indirizzo email a cui è stato inviato.

I membri possono scegliere impostazioni più restrittive di quelle della Fleet, ma non meno restrittive. Le loro scelte vengono conservate e ripristinate se la Fleet torna a Standard.

## Uguale per entrambi i livelli

Non viene inviato nulla senza la tua approvazione: vedi ogni bozza e premi **Invia**. Fallo e gli agenti di programmazione funzionano allo stesso modo. Per accedere serve sempre un codice di autenticazione o una passkey.
