---
title: TickTick
area: connections
summary: Importez vos tâches TickTick et synchronisez-les avec vos tâches.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## Connecter TickTick

Dans **Connexions**, choisissez **+ Ajouter**, puis **TickTick**. Choisissez **Se connecter avec TickTick** si l’option est proposée. Sinon, ouvrez **Paramètres** dans TickTick, puis **Compte** et **Jeton API**. Copiez le jeton et collez-le dans The Machine. Choisissez **En ajouter un autre** pour connecter un autre compte. The Machine refuse les identifiants qu’elle reconnaît comme déjà connectés.

Si TickTick définit une date d’expiration pour vos identifiants, la connexion vous demande de vous reconnecter une semaine avant leur expiration. Reconnectez-vous avec le même compte TickTick. Si The Machine ne peut pas vérifier qu’il s’agit du même compte, elle conserve les anciens identifiants et vous demande plutôt d’ajouter un autre compte.

Si The Machine a repris votre connexion TickTick créée manuellement, elle ne fait toujours que lire les tâches. Activez **Ajouter et clôturer des tâches** ou reconnectez le compte pour synchroniser les modifications.

Quand vous déconnectez TickTick, The Machine supprime les identifiants enregistrés et demande à TickTick de les révoquer. Un jeton API que vous avez collé reste valide dans TickTick jusqu’à ce que vous le remplaciez dans TickTick.

## Ce qui est importé

The Machine lit les tâches ouvertes de vos projets personnels et de votre boîte de réception, y compris celles sans date. Les projets partagés, les tâches attribuées à quelqu’un d’autre et les notes ne sont pas importés. Les copies de The Machine ne sont pas recréées sous forme de nouvelles tâches.

Une tâche dont l’échéance est aujourd’hui ou remonte aux deux dernières semaines devient une tâche dans The Machine. C’est aussi le cas d’une tâche détectée pour la première fois après la vérification initiale.

Quand vous cochez une tâche comme terminée dans TickTick, la tâche associée dans The Machine est généralement clôturée en une ou deux minutes, y compris pour les tâches récurrentes. Si vous modifiez ou ignorez la date d’une tâche récurrente sans la cocher, seule la date change.

## Ce qui est synchronisé vers TickTick

Quand **Ajouter et clôturer des tâches** est activé, vos autres tâches sont copiées dans **Travail - The Machine** ou **Personnel - The Machine**. Chaque copie contient son titre, sa date et, si disponible, un lien vers la tâche d’origine. The Machine ne supprime jamais rien dans TickTick.

Les statuts **Fait** et **Pas nécessaire**, ainsi que la réouverture d’une tâche, sont synchronisés lorsque TickTick le permet. Si vous renommez une tâche ou modifiez sa date dans TickTick, la modification est répercutée dans la tâche correspondante. Reporter une copie modifie son échéance, mais ne change pas sa date de début, son fuseau horaire ni son réglage « Toute la journée ». Quand la tâche est resynchronisée, elle retrouve son échéance précédente, sauf si vous l’avez modifiée dans TickTick.

Si vous supprimez votre propre tâche dans TickTick, la tâche reste ici et le lien est rompu. Supprimer une copie peut faire passer la tâche au statut **Pas nécessaire** si The Machine peut confirmer sa suppression. Si elle ne peut pas savoir si une tâche a été supprimée ou simplement masquée, elle ne modifie pas la tâche.

Une tâche déplacée vers un autre projet privé conserve son lien si The Machine détecte le déplacement. L’archivage d’un projet suspend ses liens jusqu’à ce que vous le désarchiviez. The Machine cesse de suivre les tâches d’un projet qui devient partagé.

## Ce que TickTick ne permet pas à The Machine de faire

The Machine peut trier les copies dans un projet, mais TickTick ne permet pas de les placer dans des sections. Les vérifications complètes ont lieu environ toutes les cinq minutes. Si une vérification ne permet pas de confirmer ce qui est arrivé à une tâche, The Machine ne la modifie pas.

Pour une tâche récurrente, The Machine attend que vous ne puissiez plus annuler le statut **Fait** avant de terminer l’occurrence correspondante dans TickTick. Elle ne met pas fin à la série. TickTick ne permet pas à The Machine d’annuler une occurrence terminée. Si une occurrence terminée peut correspondre à plusieurs séries, The Machine ne modifie pas la tâche, sauf si l’échéance précédente permet de trancher.

L’extension de navigateur The Machine: Tasks n’ajoute pas de boutons à TickTick.
