---
title: Google Search Console
area: connections
summary: Suivez les performances de vos sites dans la recherche Google avec Google Search Console. L’intégration est en lecture seule.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: b710bafa4e20806c
---
## Données consultées

Pour chaque site que vous suivez : les clics, les impressions, le taux de clics et la position moyenne par jour. Les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée. Google met deux ou trois jours à stabiliser les données d’une journée. Les chiffres les plus récents ont donc quelques jours de retard.

Chaque nouvelle journée actualise aussi un aperçu des 28 derniers jours : une comparaison avec les 28 jours précédents, vos principales recherches et pages, ainsi que celles qui ont nettement gagné ou perdu des clics. Google exclut les recherches peu fréquentes, les résultats de recherche totalisent donc moins que le total des clics.

Posez des questions sur ces chiffres dans le chat ou consultez-les dans la recherche. Ils ne créent jamais de tâches.

## Fonctionnalités

Aucune action dans Search Console. L’intégration est en lecture seule et ne modifie jamais vos sites, vos sitemaps ni vos utilisateurs.

## Autorisations demandées

L’autorisation de consulter les données Search Console du compte Google que vous choisissez. Il s’agit d’une connexion distincte : ce que ce compte utilise déjà ici, comme les e-mails et l’agenda, reste inchangé.

L’intégration fonctionne sur une Machine installée sur votre ordinateur, une fois Gmail ou Google Agenda connecté avec votre propre application Google. Elle n’est pas encore disponible sur les Machines que nous hébergeons.

## Connexion

1. Dans le tableau de bord : **Connexions**, **Statistiques**, Google Search Console. Sur votre ordinateur, `assistant connect search_console` permet aussi d’y accéder.
2. Gardez **Travail** ou choisissez **Perso**, puis appuyez sur **Connecter**.
3. Choisissez le compte Google avec lequel vous ouvrez Search Console, appuyez sur **Ouvrir Google**, puis autorisez l’accès.
4. Cochez les sites à suivre, autant que vous voulez, puis appuyez sur **Suivre**. Ceux qui ont enregistré des clics au cours des 28 derniers jours sont déjà cochés.

Une **propriété de domaine** couvre tout un domaine et toutes ses adresses. Un **Préfixe d’URL** ne couvre que les adresses qui commencent exactement par celle-ci. Une adresse incluse dans un domaine de votre liste apparaît en dessous, sans être cochée : les chiffres du domaine incluent déjà ses visites. Cochez-la aussi pour la consulter séparément. Chaque élément conserve ses propres chiffres, ne les additionnez pas.

Faites-le dans l’app The Machine, sur votre téléphone ou votre ordinateur : la configuration se poursuit automatiquement une fois l’accès autorisé. C’est aussi le cas dans un navigateur ouvert sur l’ordinateur de la Machine.

Dans un autre navigateur, appuyez sur **Ouvrir dans l’app The Machine** : la configuration s’y poursuit et la page que vous avez quittée s’ouvre automatiquement. Pas d’app sur cet appareil ? Appuyez sur **Télécharger l’app** ou sur **Coller une adresse à la place** : autorisez l’accès, puis copiez l’adresse de la page qui ne s’ouvre pas et collez-la dans le tableau de bord.

Vous avez fermé la page de Google ou vous êtes revenu trop tard ? La configuration est toujours ouverte : appuyez sur **Rouvrir Google**.

Si un message indique que l’API Search Console est désactivée dans votre projet Google Cloud, appuyez sur **Ouvrir Google Cloud**. Connectez-vous avec le compte qui a créé votre application Google, appuyez sur **Activer**, attendez une minute, puis appuyez sur **Réessayer**. Si Google met fin à la connexion par la suite, Search Console vous demandera de vous reconnecter dans **Connexions**.

## Modifier vos sites

Ouvrez Search Console dans **Connexions**, **Détails**, puis appuyez sur **Modifier** à côté de **Sites**. Pas besoin de vous reconnecter. Un site que vous décochez ne reçoit plus de nouvelles données, mais celles déjà présentes restent. **Reconnecter** sert uniquement à vous reconnecter.

## Suppression

Dans le tableau de bord : **Connexions**, ouvrez Search Console, puis **Détails** et appuyez sur **Déconnecter**. Les identifiants de connexion sont supprimés de votre Machine. Les données déjà importées restent.
