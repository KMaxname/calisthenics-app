# Mettre l'appli en ligne (gratuit) et l'installer sur le téléphone

Architecture : Render (héberge l'appli, gratuit) + Neon (base de données Postgres gratuite et permanente).
Tes données sont dans Neon, pas dans Render : elles survivent aux redémarrages.

## 1. Mettre le code sur GitHub
1. Crée un compte sur github.com, puis installe **GitHub Desktop** (desktop.github.com).
2. Dézippe `wger-calisthenics-lot2.zip` : tu obtiens un dossier `calisthenics-app`.
3. GitHub Desktop > File > Add local repository > choisis `calisthenics-app` > « create a repository » > Create.
4. Commit (bouton bleu « Commit to main »), puis **Publish repository** (garde « Keep this code private » coché).

## 2. Créer la base chez Neon
1. neon.com > Sign up > New project. Région : Singapore (la plus proche des Philippines).
2. Copie la « Connection string » (elle commence par `postgresql://`).
   Si elle finit par `&channel_binding=require`, supprime cette partie.

## 3. Déployer chez Render
1. render.com > Sign up avec GitHub > New > **Blueprint** > choisis ton dépôt > Apply.
   (Ou New > Web Service > ton dépôt > Language: Docker > Instance type: Free.)
2. Renseigne les variables demandées :
   - `PS_DATABASE_URI` = la connection string Neon
   - `ADMIN_PASSWORD` = un mot de passe long (c'est le mot de passe du compte `admin`)
   - `SITE_URL` et `CSRF_TRUSTED_ORIGINS` = mets `https://exemple.onrender.com` pour l'instant
3. Attends la fin du déploiement (5 à 10 min). Render affiche l'adresse réelle, du type
   `https://calisthenics-xxxx.onrender.com`.
4. Va dans Environment, remplace `SITE_URL` et `CSRF_TRUSTED_ORIGINS` par cette adresse exacte
   (https, sans `/` à la fin), enregistre : Render redéploie.

## 3 bis. Premier lancement
Ouvre `https://TON-ADRESSE/fr/user/login`, identifiant `admin`, mot de passe = `ADMIN_PASSWORD`.
Le premier démarrage remplit la base (1 à 3 min). Ensuite va sur « Progrès ».

## 4. Installer sur le téléphone
- iPhone : ouvre l'adresse dans **Safari** > bouton Partager > « Sur l'écran d'accueil ».
- Android : Chrome > menu ⋮ > « Installer l'application » ou « Ajouter à l'écran d'accueil ».

## À savoir
- Plan gratuit Render : l'appli s'endort après 15 min sans visite. Le premier chargement
  suivant prend environ 1 min. Ouvre-la avant ta séance.
- Pour qu'elle reste éveillée, tu peux créer un ping gratuit sur cron-job.org toutes les
  10 minutes vers ton adresse (cela consomme les 750 h gratuites par mois, ce qui suffit pour un seul service).
- Inscription publique désactivée : seul le compte `admin` existe. Ne partage pas l'adresse avec ton mot de passe.
- Si « CSRF verification failed » : `CSRF_TRUSTED_ORIGINS` n'est pas exactement ton adresse https.
- Licence AGPL-3.0 : si tu donnes accès à d'autres personnes, tu dois leur fournir le code source.
