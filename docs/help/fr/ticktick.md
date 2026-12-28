---
title: TickTick
area: connections
summary: Importez vos tâches TickTick et synchronisez-les avec vos tâches à faire.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 09ba3d17b03bb4af
---
## Connecter TickTick

Dans **Connexions**, ouvrez **Projets et tâches**, puis **TickTick**. Sélectionnez **Se connecter avec TickTick** si cette option est proposée. Vous pouvez aussi ouvrir les **Paramètres** de TickTick, puis **Compte** et **Jeton API**. Copiez le jeton et collez-le dans The Machine. Sélectionnez **En ajouter un autre** pour ajouter un autre compte. The Machine refuse toute connexion qu’elle reconnaît comme déjà établie.

Si TickTick définit une date d’expiration pour vos identifiants, la connexion vous demande de vous reconnecter une semaine avant leur expiration. Reconnectez-vous avec le même compte TickTick. Si The Machine ne peut pas vérifier qu’il s’agit du même compte, elle conserve les anciens identifiants et vous demande plutôt d’ajouter un autre compte.

Si The Machine a repris votre connexion TickTick personnalisée, elle continue de lire uniquement les tâches. Activez **Ajouter et clôturer des tâches** ou reconnectez-vous pour synchroniser les modifications dans les deux sens.

Lorsque vous déconnectez TickTick, The Machine supprime les identifiants enregistrés et demande à TickTick de les révoquer. Un jeton API que vous avez collé reste valide dans TickTick jusqu’à ce que vous le remplaciez sur TickTick.

## Ce qui est importé

The Machine lit les tâches ouvertes de vos projets personnels et de votre boîte de réception, y compris celles sans date. Les projets partagés, les tâches attribuées à une autre personne et les notes ne sont pas importés. Les copies créées par The Machine ne sont pas réimportées comme de nouvelles tâches à faire.

Une tâche dont l’échéance est aujourd’hui ou remonte à deux semaines au plus devient une tâche à faire. C’est aussi le cas d’une nouvelle tâche détectée après la première vérification.

En général, cocher une tâche dans TickTick clôture la tâche à faire qui lui est associée en une ou deux minutes, y compris pour les tâches récurrentes. Si vous modifiez ou ignorez la date d’une tâche récurrente sans la cocher, seule la date change.

## Ce qui est synchronisé dans TickTick

Lorsque **Ajouter et clôturer des tâches** est activé, vos autres tâches à faire sont copiées dans **Work - The Machine** ou **Personal - The Machine**. Chaque copie reprend le titre et la date de la tâche, ainsi qu’un lien vers celle-ci lorsqu’il est disponible. The Machine ne supprime jamais rien dans TickTick.

Les états Fait et Pas nécessaire, ainsi que la réouverture d’une tâche, sont synchronisés lorsque TickTick le permet. Toute modification du titre ou de la date dans TickTick est répercutée sur la tâche à faire. Mettre une copie en attente modifie son échéance sans toucher à sa date de début, à son fuseau horaire ni à son réglage « toute la journée ». Lorsque la tâche revient, son échéance précédente est rétablie, sauf si vous l’avez modifiée dans TickTick.

Si vous supprimez votre tâche dans TickTick, la tâche à faire reste ici et son lien est supprimé. La suppression d’une copie peut marquer la tâche à faire comme Pas nécessaire si The Machine peut confirmer la suppression. Si elle ne peut pas déterminer si une tâche a été supprimée ou simplement masquée, elle ne modifie pas la tâche à faire.

Lorsqu’une tâche est déplacée vers un autre projet privé, son lien est conservé si The Machine détecte le déplacement. L’archivage d’un projet met ses liens en pause jusqu’à ce que vous le désarchiviez. The Machine cesse de suivre les tâches d’un projet qui devient partagé.

## Ce que TickTick ne permet pas à The Machine de faire

The Machine peut trier les copies dans un projet, mais TickTick ne permet pas de les placer dans des sections. Les vérifications complètes ont lieu environ toutes les cinq minutes. Si une vérification ne permet pas de confirmer ce qui est arrivé à une tâche, The Machine ne modifie pas la tâche à faire.

Pour une tâche récurrente, The Machine attend que vous ne puissiez plus annuler l’état Fait avant de marquer l’occurrence comme terminée dans TickTick. Elle ne met pas fin à la série. TickTick ne permet pas à The Machine d’annuler une occurrence terminée. Si une occurrence terminée peut correspondre à plusieurs séries, The Machine ne modifie pas la tâche à faire, sauf si l’échéance précédente permet de trancher.

L’extension de navigateur The Machine: Tasks n’ajoute aucun bouton dans TickTick.
