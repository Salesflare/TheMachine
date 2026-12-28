---
title: Santé de votre Machine
area: connections
summary: Le journal de votre Machine l’aide à repérer ses propres problèmes. Il est en lecture seule.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## Ce qu’elle lit

Le journal de votre Machine : les exécutions échouées, les transferts refusés, les messages Telegram qui ne sont pas partis et les erreurs de The Machine. Une tâche vous signale quand quelque chose doit être réparé.

Une tâche peut apparaître lorsque les enregistrements locaux confirment que votre message dans le chat privé du bot Telegram est resté sans réponse. The Machine a peut-être arrêté de fonctionner avant d’envoyer une réponse, ou Telegram n’a peut-être pas réussi à la distribuer. La tâche indique la date et l’heure de votre message. Ouvrez le chat et répondez à votre message d’origine. Le texte de la demande n’est pas inclus dans l’examen.

Tant qu’une réponse peut encore être envoyée à nouveau ou que sa distribution reste incertaine, l’alerte reste dans Santé de votre Machine. Si la réponse est confirmée par la suite, la tâche se ferme automatiquement.

Sur votre propre ordinateur, Santé de votre Machine peut aussi vous proposer **Terminer l’installation de la dernière mise à jour** : une partie d’une mise à jour nécessite un court redémarrage pendant la nuit, mais cela n’a pas été possible pendant plusieurs nuits. Demandez-le dans son chat et The Machine s’en charge. La tâche se ferme automatiquement une fois cette étape terminée.

Si la mise à jour nocturne échoue, ou si votre Machine n’a pas été à jour depuis plus d’une semaine (l’ordinateur est éteint ou en veille chaque nuit, une opération s’exécute chaque nuit ou la mise à jour est désactivée), une tâche **La mise à jour nécessite votre attention** vous indique la raison. Elle se ferme automatiquement une fois la mise à jour installée.

La plupart des mises à jour échouées ne nécessitent aucune intervention de votre part : une nouvelle tentative est faite la nuit suivante. Si vous pouvez faire quelque chose, comme mettre à jour Node.js ou redémarrer l’ordinateur, la tâche vous l’indique. Vous pouvez aussi le demander dans son chat et The Machine examine la situation.

## Correctifs mis de côté par une mise à jour

Lorsqu’une mise à jour de The Machine rend l’un de ses propres correctifs incompatible avec la nouvelle version, elle met ce correctif de côté et continue, pour que votre Machine ne reste jamais sur une ancienne version. Une tâche **Refaire un correctif mis de côté par la mise à jour** indique de quel correctif il s’agit.

Avec **Refaire**, votre Machine recrée le correctif sur la nouvelle version, comme pour n’importe quel correctif qu’elle apporte elle-même : vous voyez la modification et appuyez sur **Fusionner le correctif**. Une fois le correctif fusionné, l’ancienne copie est supprimée. Vous pouvez aussi fermer la tâche.

## Vos fichiers conservés par une mise à jour

Lorsqu’une nouvelle version ajoute un fichier qui porte le même nom que l’un de ceux que vous avez ajoutés, la mise à jour renomme votre fichier au lieu de l’écraser, puis continue. Une tâche indique combien de fichiers ont été conservés et donne pour chacun l’ancien et le nouveau nom. Fermez-la une fois que vous les avez vérifiés.

## Ce qu’elle peut faire

Elle vérifie les enregistrements locaux. Elle ne renvoie pas les messages.

## La connecter

- Sur une Machine hébergée, elle se trouve sur votre page de configuration, sous **Plus de sources**, sous le nom Santé de votre Machine. Une par Machine.
- Sur votre propre ordinateur : **Connexions**, **Autres**, Santé de votre Machine. Vous pouvez aussi lancer `assistant connect gateway`.

## La supprimer

- Dans le tableau de bord : **Connexions**, ouvrez-la, puis **Détails** et **Déconnecter**.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de son nom sur votre page de configuration.

Il n’y a rien à désinstaller ailleurs.
