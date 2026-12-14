---
title: État de santé de votre Machine
area: connections
summary: Le journal interne de votre Machine, pour qu’elle repère ses propres problèmes. Elle ne fait que lire.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## Ce qu’elle consulte

Le journal interne de votre Machine : les exécutions échouées, les transferts refusés, les messages Telegram qui ne sont pas partis et les erreurs de The Machine. Une tâche vous signale quand quelque chose doit être corrigé.

Une tâche peut apparaître lorsque les enregistrements locaux confirment que votre message dans le chat privé du bot Telegram est resté sans réponse. The Machine a peut-être cessé de fonctionner avant d’envoyer une réponse, ou Telegram n’a peut-être pas réussi à la distribuer. La tâche indique la date et l’heure de votre message. Ouvrez ce chat et répondez à votre message d’origine. Le texte de la demande n’est pas pris en compte dans l’analyse.

Tant qu’une réponse peut encore être renvoyée ou que sa distribution reste incertaine, l’alerte reste dans l’état de santé de votre Machine. Si la distribution d’une réponse est confirmée par la suite, la tâche se ferme automatiquement.

Sur votre ordinateur personnel, l’état de santé de votre Machine peut aussi afficher **Terminer l’installation de la dernière mise à jour** : une partie d’une mise à jour nécessite un bref redémarrage pendant la nuit, mais cela n’a pas été possible certaines nuits. Demandez-le dans son chat, et The Machine terminera l’installation. La tâche se ferme automatiquement une fois cette partie installée.

Si la mise à jour nocturne échoue, ou si votre Machine n’a pas été à jour depuis plus d’une semaine (l’ordinateur est éteint ou en veille chaque nuit, un processus s’exécute chaque nuit, ou la mise à jour est désactivée), une seule tâche apparaît : **La mise à jour nécessite votre attention**, avec la raison. Votre version continue de fonctionner. Demandez-le dans son chat, et The Machine examinera le problème. La tâche se ferme automatiquement une fois la mise à jour installée.

## Correctifs mis de côté par une mise à jour

Lorsqu’une mise à jour de The Machine rend l’un de ses propres correctifs incompatible avec la nouvelle version, la mise à jour met ce correctif de côté et continue, pour que votre Machine ne reste jamais sur une ancienne version. Une tâche, **Refaire un correctif mis de côté par la mise à jour**, indique de quel correctif il s’agit.

Avec **Refaire**, votre Machine recrée le correctif pour la nouvelle version, comme pour n’importe lequel de ses propres correctifs : vous voyez la modification et appuyez sur **Fusionner le correctif**. Une fois le correctif fusionné, l’ancienne version est supprimée. Vous pouvez aussi fermer la tâche.

## Fichiers personnels conservés lors d’une mise à jour

Lorsqu’une nouvelle version contient un fichier portant le même nom que l’un de vos fichiers, la mise à jour renomme votre fichier au lieu de l’écraser, puis continue. Une tâche indique combien de fichiers ont été conservés et répertorie leurs anciens et nouveaux noms. Fermez-la après les avoir vérifiés.

## Ce qu’elle peut faire

Elle consulte les enregistrements locaux. Elle ne renvoie pas les messages.

## La connecter

- Sur une Machine hébergée, elle figure sur votre page de configuration, sous **Plus de sources**, sous le nom Santé de votre Machine. Une par Machine.
- Sur votre ordinateur personnel : **Connexions**, **Autres**, Santé de votre Machine. Vous pouvez aussi exécuter `assistant connect gateway`.

## La supprimer

- Dans le tableau de bord : **Connexions**, ouvrez-la, puis **Détails** et **Déconnecter**.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de celle-ci, sur votre page de configuration.

Vous n’avez rien à désinstaller ailleurs.
