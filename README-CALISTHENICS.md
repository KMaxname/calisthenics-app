# Wger Training — projet personnalisé

Cette base est un fork de **wger** adapté pour devenir une application personnelle de calisthenics et de renforcement musculaire.

## Objectif produit

- Une seule personne utilisatrice au quotidien.
- Interface française, pensée en priorité pour iPhone.
- Web app installable (PWA) et accessible depuis un hébergement en ligne.
- Calisthenics et renforcement musculaire, avec progressions par niveau.
- Programmes, séances, séries, répétitions, temps de maintien et repos.
- Suivi des performances, records, calendrier et poids corporel.
- Bibliothèque d'exercices filtrée selon le matériel disponible (barre de traction et chaise).
- Objectifs personnels et rappels à développer dans les prochaines étapes.
- Aucune fonctionnalité de journal alimentaire, repas, calories ou macros dans l'interface.

## Structure du dépôt

- `backend/` : serveur Django et API wger.
- `frontend/` : interface React wger.

Le frontend wger est une bibliothèque de composants intégrée au serveur Django ; son README upstream précise qu'il n'est pas destiné à être utilisé seul. Le serveur fournit l'authentification, la base de données, les API et les pages. La configuration PWA est amorcée dans les fichiers frontend et le template Django.

## Modifications déjà amorcées

- Retrait des pages, routes et menus de nutrition du parcours React.
- Retrait du journal alimentaire du calendrier.
- Filtrage initial de la bibliothèque sur les équipements disponibles : barre de traction, poids du corps et chaise (équipement ajouté au jeu de données).
- Retrait de la carte nutritionnelle du tableau de bord.
- Retrait des routes web et API nutrition du routeur Django.
- Remplacement de la navigation mobile par une barre inférieure adaptée à l'iPhone.
- Palette visuelle plus sobre (vert profond, fond clair).
- Métadonnées PWA, manifeste français et service worker ajoutés au template Django. Le service worker ne met en cache que les fichiers statiques ; les pages privées et les API restent en réseau uniquement.
- Les mesures de poids corporel et les entraînements restent dans le périmètre.

## Limites connues de ce premier lot

La nutrition n'est plus accessible depuis la navigation, les routes web/API principales, le tableau de bord et le calendrier. **Le module Django `wger.nutrition` et certains fichiers React historiques sont toutefois encore présents dans le dépôt** : ils sont conservés temporairement pour éviter de casser les dépendances internes et les migrations avant leur suppression définitive.

Le dépôt est une première base de travail, pas encore une application prête à publier. Les éléments suivants restent à développer :

1. Finaliser le retrait des dépendances nutritionnelles résiduelles du backend et des composants de mesures.
2. Ajouter les objectifs personnels et les progressions calisthenics avec persistance en base.
3. Filtrer et compléter la bibliothèque pour la barre de traction, la chaise et le poids du corps.
4. Concevoir un tableau de bord mobile dédié plutôt que le dashboard générique actuel.
5. Ajouter un vrai système de rappels (les notifications iOS nécessitent une PWA installée et une configuration push).
6. Limiter l'inscription à ton compte personnel après sa création.
7. Tester les migrations, les API, les tests React et le build de production.
8. Déployer sur un hébergement HTTPS avec base PostgreSQL et sauvegardes.

## Vérifications de cette étape

- Syntaxe Python : les 796 fichiers Python du backend ont été compilés en mémoire sans erreur.
- Build React/TypeScript : non validé. L'installation des dépendances npm a dépassé le délai disponible ; le build et les tests frontend restent donc à exécuter dans un environnement Node compatible.

## Démarrage local

Le backend wger est prévu pour être exécuté avec sa configuration Docker officielle. Pour le frontend, prévoir Node.js **22.22.2 ou plus récent** (les dépendances actuelles signalent une version minimale supérieure à 22.16). Le frontend React est intégré au serveur et doit être construit dans le package `@wger-project/react-components`, puis servi par Django. Voir les README upstream dans `backend/README.md` et `frontend/README.md`.

## Licences

Les deux dépôts upstream sont sous **GNU AGPL-3.0-or-later**. Le code modifié reste soumis à cette licence. Les images et données d'exercices peuvent avoir des licences séparées : conserver leurs attributions et vérifier chaque ressource avant redistribution.


## Lot 2 : parcours de progression

- Nouveau module Django `wger.progressions` : parcours (Skill), étapes (SkillStep), parcours suivis (UserSkill) et performances (StepLog). Migration de données incluse : 6 parcours (traction, muscle-up, pistol squat, L-sit, front lever, poirier), de l'étape accessible à la figure complète.
- API : `/api/v2/skill/`, `/api/v2/user-skill/`, `/api/v2/step-log/` (authentification obligatoire, données isolées par utilisateur).
- Règle de déblocage : étape suivante après 2 séances de suite à la cible (séries x valeur). Tu choisis ton étape de départ et tu peux redescendre ou monter à la main.
- Frontend : page « Progrès » (barre du bas) avec liste des parcours, choix du niveau de départ, saisie des performances et frise des étapes.
- Tests : `python manage.py test wger.progressions` (7 tests OK). `vite build` OK (Node 22).
- Reste : objectifs personnels (poids, régularité), carte « Progrès » sur le tableau de bord, rappels, suppression définitive du module nutrition, hébergement.

## Lot 3 : carte « Progrès » et mise en ligne

- Carte « Progrès » sur le tableau de bord (étape en cours, validation, barre d'avancement).
- Mise en ligne gratuite : `Dockerfile`, `render.yaml`, `deploy/start.sh`, `backend/settings/render.py` ; guide pas à pas dans `DEPLOIEMENT.md`.
- Testé en local (hors Docker) : build des assets, injection du frontend, collectstatic, bootstrap, connexion, page Progrès, API (6 parcours), bundle servi par WhiteNoise.
