---
title: Santé de votre Machine
area: connections
summary: Le journal de votre Machine, pour qu’elle détecte ses propres problèmes. Lecture seule.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## Ce qu’elle consulte

Le journal de votre Machine : les exécutions échouées, les transferts refusés, les messages Telegram non envoyés et les erreurs de The Machine. Une tâche vous indique quand quelque chose doit être corrigé.

Une tâche peut apparaître lorsque les journaux locaux confirment que votre message dans le chat privé du bot Telegram est resté sans réponse. The Machine a peut-être cessé de fonctionner avant d’envoyer une réponse, ou Telegram n’a peut-être pas réussi à la transmettre. La tâche indique la date et l’heure de votre message. Ouvrez ce chat et répondez à votre message d’origine. Le texte de la demande n’est pas pris en compte dans cette vérification.

Tant qu’une réponse peut encore être renvoyée ou que sa transmission reste incertaine, l’alerte reste dans Santé de votre Machine. Si la réponse est confirmée par la suite, la tâche se ferme automatiquement.

Sur votre propre ordinateur, Santé de votre Machine peut aussi vous proposer **Terminer l’installation de la dernière mise à jour** : une partie de la mise à jour nécessite un bref redémarrage pendant la nuit, et plusieurs nuits n’ont pas suffi. Demandez-le dans son chat et The Machine terminera l’installation. La tâche se ferme automatiquement une fois cette partie installée.

## Correctifs mis de côté par une mise à jour

Lorsqu’une mise à jour de The Machine rend l’un de ses propres correctifs incompatible avec la nouvelle version, elle met ce correctif de côté et poursuit la mise à jour. Votre Machine ne reste ainsi jamais sur une ancienne version. Une tâche, **Refaire un correctif mis de côté par la mise à jour**, indique de quel correctif il s’agit.

Avec **Refaire**, votre Machine recrée le correctif sur la nouvelle version, comme pour ses autres correctifs : vous voyez la modification et appuyez sur **Fusionner le correctif**. Une fois le correctif fusionné, l’ancienne copie est supprimée. Vous pouvez aussi fermer la tâche.

## Vos fichiers conservés par une mise à jour

Lorsqu’une nouvelle version contient un fichier portant le même nom qu’un fichier que vous avez ajouté, la mise à jour renomme votre fichier au lieu de l’écraser, puis continue. Une tâche indique le nombre de fichiers conservés et liste leurs anciens et nouveaux noms. Fermez-la après les avoir vérifiés.

## Ce qu’elle peut faire

Elle consulte les journaux locaux. Elle ne renvoie pas les messages.

## La connecter

- Sur une Machine hébergée, elle se trouve sur votre page de configuration, sous **Plus de sources**, sous le nom Santé de votre Machine. Une par Machine.
- Sur votre propre ordinateur : **Connexions**, **Autres**, Santé de votre Machine. Vous pouvez aussi exécuter `assistant connect gateway`.

## La supprimer

- Dans le tableau de bord : **Connexions**, ouvrez-la, puis sélectionnez **Détails** et **Déconnecter**.
- Sur une Machine hébergée, vous pouvez aussi sélectionner **Retirer** à côté de celle-ci sur votre page de configuration.

Il n’y a rien d’autre à désinstaller.
