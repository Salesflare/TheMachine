---
title: Livelli di sicurezza
area: security
summary: Un solo interruttore, Standard o Prudente, imposta le tue opzioni di sicurezza e privacy. L’amministratore di una Fleet di lavoro sceglie il livello per la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Due livelli

Apri **Impostazioni**, poi **Sicurezza**.

- **Standard**: le impostazioni predefinite di oggi. Non cambia nulla.
- **Prudente**: più restrittivo, per quando vuoi meno informazioni sul telefono e condividere meno.

Un livello è un punto di partenza. Se poi modifichi un’impostazione, il livello diventa **Personalizzato**. Scegli di nuovo un livello per ripristinarne le impostazioni.

## Cosa cambia per te con Prudente

- **Testo nelle notifiche** disattivato: una notifica dice «Nuova attività» o «Pronta», non cosa dice l’attività.
- **Proponi di salvare gli accessi** disattivato. Gli accessi ai siti che hai salvato restano finché non tocchi **Dimentica tutti gli accessi salvati**.
- **Cerca i contatti di lavoro**, **Proponi di condividere apprendimenti** e **Condividi cosa si chiede all’aiuto** disattivati.
- **Controlla quali dei miei contatti hanno una Machine** e **Lascia che mi trovi chi ha la mia email** disattivati.
- **Cosa possono chiedere altre Machine alla mia** impostato su **Disattivata**: nessuna pianificazione con altre Machine. Vedi [Amici e Network](friends.md#scheduling-with-other-machines).
- In una Fleet di famiglia, gli orari di disponibilità richiedono prima il tuo consenso. Con gli amici, il contesto della riunione viene rifiutato.

Con Prudente, la cronologia viene conservata come con Standard: ciò che ha fatto la tua Machine resta finché non elimini ciò a cui si riferisce, protetto su disco allo stesso modo.

## Il livello di una Fleet di lavoro

Chi possiede la Fleet o la amministra sceglie il livello nelle impostazioni della Fleet: in **Impostazioni** › **Account**, premi **Fleet**. Tutti nella Fleet lo vedono. Quando è impostato su Prudente:

- Le risposte ai colleghi attendono la tua approvazione, senza nomi e solo riguardo alle persone dei tuoi account di lavoro.
- Anche le presentazioni e i passaggi attendono la tua approvazione.
- Il Graph del team condivide le email dei clienti senza i relativi allegati.
- Le notifiche delle attività di lavoro non mostrano il testo.
- I contatti di lavoro non vengono cercati.
- La tua Machine non controlla i tuoi contatti su Network né permette di trovarti tramite email, a meno che tu non abbia attivato questa opzione.
- Tutti devono accedere di nuovo ogni 7 giorni.
- Un link d’invito funziona solo per l’indirizzo email a cui è stato inviato.

I membri possono scegliere impostazioni più restrittive di quelle della Fleet, ma non meno restrittive. Le loro scelte restano salvate e tornano attive se la Fleet passa di nuovo a Standard.

## Uguale per entrambi

Non viene inviato nulla senza la tua approvazione. Fallo e gli agenti di programmazione funzionano allo stesso modo. Per accedere serve sempre un codice di autenticazione o una passkey.
