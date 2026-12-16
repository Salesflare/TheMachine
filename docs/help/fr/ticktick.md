---
title: TickTick
area: connections
summary: Importez vos tâches TickTick et synchronisez-les avec vos tâches.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## Connecter TickTick

Dans **Connexions**, choisissez **+ Ajouter**, puis **TickTick**. Choisissez **Se connecter avec TickTick** si cette option est proposée. Vous pouvez aussi ouvrir les **Paramètres** de TickTick, puis **Compte**, puis **Jeton API**. Copiez le jeton et collez-le dans The Machine. Choisissez **En ajouter un autre** pour connecter un autre compte. The Machine refuse un identifiant qu’elle reconnaît comme déjà connecté.

Si TickTick définit une date d’expiration pour votre identifiant, la connexion vous demande de vous reconnecter une semaine avant son expiration. Reconnectez-vous avec le même compte TickTick. Si The Machine ne peut pas vérifier qu’il s’agit du même compte, elle conserve l’ancien identifiant et vous demande plutôt d’ajouter un autre compte.

Si The Machine a repris votre connexion TickTick créée manuellement, elle ne fait toujours que lire les tâches. Activez **Ajouter et clôturer des tâches** ou reconnectez-la pour synchroniser les modifications.

Quand vous déconnectez TickTick, The Machine supprime l’identifiant enregistré et demande à TickTick de le révoquer. Un jeton API que vous avez collé reste valide dans TickTick jusqu’à ce que vous le remplaciez dans TickTick.

## Ce qui est importé

The Machine lit les tâches ouvertes de vos projets personnels et de votre boîte de réception, y compris celles sans date. Les projets partagés, les tâches attribuées à quelqu’un d’autre et les notes ne sont pas importés. Les copies de The Machine ne sont pas réimportées comme de nouvelles tâches.

Une tâche dont l’échéance est aujourd’hui ou remonte aux deux dernières semaines devient une tâche. C’est aussi le cas d’une tâche détectée pour la première fois après la vérification initiale. TickTick n’indique pas à The Machine quand une tâche a été créée. Elle ne peut donc pas savoir quelles tâches sans date étaient nouvelles avant votre connexion.

## Ce qui est renvoyé

Lorsque **Ajouter et clôturer des tâches** est activé, vos autres tâches sont copiées dans **Travail - The Machine** ou **Personnel - The Machine**. Chaque copie contient son titre, sa date et, si disponible, un lien vers la tâche d’origine. The Machine ne supprime jamais rien dans TickTick.

Les états Fait et Pas nécessaire, ainsi que la réouverture d’une tâche, sont synchronisés lorsque TickTick le permet. Un changement de titre ou de date dans TickTick est répercuté sur la tâche. Reporter une copie modifie son échéance, mais ne change pas sa date de début, son fuseau horaire ni son réglage « toute la journée ». Quand la tâche revient, son échéance précédente est rétablie, sauf si vous l’avez modifiée dans TickTick.

Si vous supprimez votre propre tâche dans TickTick, la tâche reste ici et son lien est supprimé. La suppression d’une copie peut marquer la tâche comme Pas nécessaire lorsque The Machine peut confirmer la suppression. Si elle ne peut pas savoir si une tâche a été supprimée ou simplement déplacée hors de la vue, elle ne modifie pas la tâche.

Une tâche déplacée vers un autre projet privé conserve son lien si The Machine détecte le déplacement. L’archivage d’un projet suspend ses liens jusqu’à ce que vous le désarchiviez. The Machine cesse de suivre les tâches d’un projet qui devient partagé.

## Ce que TickTick ne permet pas à The Machine de faire

The Machine peut trier les copies dans un projet, mais TickTick ne permet pas de les placer dans des sections. Les vérifications ont lieu environ toutes les cinq minutes. Si une vérification ne renvoie qu’une partie de l’historique, The Machine ne devine pas quelles tâches ont été terminées ou supprimées.

Pour une tâche récurrente, The Machine attend que vous ne puissiez plus annuler l’état Fait avant de terminer cette occurrence dans TickTick. Elle ne met pas fin à la série. TickTick ne permet pas à The Machine d’annuler une occurrence terminée ni de toujours l’associer à la suivante.

L’extension de navigateur The Machine: Tasks n’ajoute pas de boutons à TickTick.
