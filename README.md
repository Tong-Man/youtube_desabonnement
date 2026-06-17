# YouTube Subscription Manager / Gestionnaire d'Abonnements YouTube

## English

### Overview
A Python script to list all your YouTube subscriptions and interactively unsubscribe from channels with optional batch operations.

### Features
- **List all subscriptions** with channel names and IDs
- **Interactive unsubscribe** prompt for each channel
- **Dry-run mode** (`--dry-run`) to preview actions without making changes
- **Batch unsubscribe** (`--yes-all`) to unsubscribe from all channels without confirmation
- **Verbose logging** (`--verbose`) for debugging

### Prerequisites
- Python 3.7+
- A Google Cloud project with YouTube Data API v3 enabled
- OAuth 2.0 credentials (`client_secret.json`)

### Installation

#### 1. Install Python Dependencies
```bash
pip install --upgrade google-api-python-client google-auth-oauthlib
```

#### 2. Set Up Google Cloud Project & Get `client_secret.json`

**Step 1: Create a Google Cloud Project**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **Select a Project** → **New Project**
3. Enter a project name (e.g., "YouTube Unsubscriber")
4. Click **Create**

**Step 2: Enable YouTube Data API v3**
1. In the Google Cloud Console, go to **APIs & Services** → **Library**
2. Search for "YouTube Data API v3"
3. Click on it and select **Enable**

**Step 3: Create OAuth 2.0 Credentials**
1. Go to **APIs & Services** → **Credentials**
2. Click **+ Create Credentials** → **OAuth client ID**
3. If prompted, configure the OAuth consent screen first:
   - Choose **User Type: External**
   - Fill in app name and support email
   - Add your own email as a test user
   - Save & Continue
4. Back to Credentials, select **Desktop application** as the application type
5. Click **Create**
6. Click the download icon (⬇️) next to your OAuth client ID
7. Save the downloaded JSON file as `client_secret.json` in the same directory as the script

**Step 4: (Important) Add Your Account as Test User**
1. In **APIs & Services** → **OAuth consent screen**
2. Scroll to **Test users**
3. Click **+ Add users**
4. Enter your Google account email
5. Click **Add**

### Usage

#### Basic Usage (Interactive)
```bash
python youtube_desabonnement.py client_secret.json
```
You will be prompted for each subscription whether to unsubscribe.

#### Preview Changes (Dry-Run)
```bash
python youtube_desabonnement.py client_secret.json --dry-run
```
Lists subscriptions without making any changes.

#### Unsubscribe from All (No Confirmation)
```bash
python youtube_desabonnement.py client_secret.json --yes-all
```
⚠️ **WARNING**: This will unsubscribe from ALL subscriptions without asking.

#### Enable Verbose Logging
```bash
python youtube_desabonnement.py client_secret.json --verbose
```

#### Combined Options
```bash
python youtube_desabonnement.py client_secret.json --dry-run --verbose
python youtube_desabonnement.py client_secret.json --yes-all --verbose
```

### Troubleshooting

**Error: 403 access_denied**
- Ensure your Google account is added as a Test User in OAuth consent screen
- Verify YouTube Data API v3 is enabled
- Delete `token.json` (if exists) and try again

**Error: File not found**
- Ensure `client_secret.json` is in the same directory as the script
- Use the full path if necessary

**Module not found errors**
- Run: `pip install --upgrade google-api-python-client google-auth-oauthlib`

---

## Français

### Aperçu
Un script Python pour lister tous vos abonnements YouTube et vous désabonner de manière interactive avec des options de traitement par lot.

### Fonctionnalités
- **Lister tous les abonnements** avec les noms et IDs des chaînes
- **Désabonnement interactif** avec confirmation pour chaque chaîne
- **Mode simulation** (`--dry-run`) pour prévisualiser sans effectuer de changements
- **Désabonnement en masse** (`--yes-all`) sans confirmation
- **Logs détaillés** (`--verbose`) pour le débogage

### Prérequis
- Python 3.7+
- Un projet Google Cloud avec l'API YouTube Data v3 activée
- Des identifiants OAuth 2.0 (`client_secret.json`)

### Installation

#### 1. Installer les dépendances Python
```bash
pip install --upgrade google-api-python-client google-auth-oauthlib
```

#### 2. Configurer le projet Google Cloud et obtenir `client_secret.json`

**Étape 1 : Créer un projet Google Cloud**
1. Accédez à [Google Cloud Console](https://console.cloud.google.com/)
2. Cliquez sur **Sélectionner un projet** → **Nouveau projet**
3. Entrez un nom de projet (ex: "YouTube Unsubscriber")
4. Cliquez sur **Créer**

**Étape 2 : Activer l'API YouTube Data v3**
1. Dans la console Google Cloud, allez à **APIs & Services** → **Bibliothèque**
2. Cherchez "YouTube Data API v3"
3. Cliquez dessus et sélectionnez **Activer**

**Étape 3 : Créer des identifiants OAuth 2.0**
1. Allez à **APIs & Services** → **Identifiants**
2. Cliquez sur **+ Créer des identifiants** → **ID client OAuth**
3. Si invité, configurez d'abord l'écran de consentement OAuth :
   - Choisissez **Type d'utilisateur : Externe**
   - Remplissez le nom de l'appli et l'email de support
   - Ajoutez votre propre email comme utilisateur test
   - Enregistrez & Continuez
4. De retour à Identifiants, sélectionnez **Application de bureau** comme type
5. Cliquez sur **Créer**
6. Cliquez sur l'icône de téléchargement (⬇️) à côté de votre ID client OAuth
7. Enregistrez le fichier JSON téléchargé sous le nom `client_secret.json` dans le même répertoire que le script

**Étape 4 : (Important) Ajouter votre compte comme utilisateur test**
1. Dans **APIs & Services** → **Écran de consentement OAuth**
2. Descendez à **Utilisateurs test**
3. Cliquez sur **+ Ajouter des utilisateurs**
4. Entrez votre adresse email Google
5. Cliquez sur **Ajouter**

### Utilisation

#### Utilisation de base (mode interactif)
```bash
python youtube_desabonnement.py client_secret.json
```
Vous serez invité pour chaque abonnement à confirmer la désinscription.

#### Prévisualiser les changements (simulation)
```bash
python youtube_desabonnement.py client_secret.json --dry-run
```
Liste les abonnements sans effectuer de changements.

#### Se désabonner de tous (sans confirmation)
```bash
python youtube_desabonnement.py client_secret.json --yes-all
```
⚠️ **ATTENTION** : Cela va supprimer TOUS vos abonnements sans confirmation.

#### Activer les logs détaillés
```bash
python youtube_desabonnement.py client_secret.json --verbose
```

#### Options combinées
```bash
python youtube_desabonnement.py client_secret.json --dry-run --verbose
python youtube_desabonnement.py client_secret.json --yes-all --verbose
```

### Dépannage

**Erreur : 403 access_denied**
- Assurez-vous que votre compte Google est ajouté comme utilisateur test dans l'écran de consentement OAuth
- Vérifiez que l'API YouTube Data v3 est activée
- Supprimez `token.json` (s'il existe) et réessayez

**Erreur : Fichier non trouvé**
- Assurez-vous que `client_secret.json` est dans le même répertoire que le script
- Utilisez le chemin complet si nécessaire

**Erreurs de module non trouvé**
- Exécutez : `pip install --upgrade google-api-python-client google-auth-oauthlib`

---

## Code Overview / Aperçu du code

### Main Functions / Fonctions principales

- **`get_authenticated_service(client_secrets_file)`**: Authenticates with Google using OAuth 2.0
- **`list_my_subscriptions(youtube)`**: Fetches all subscriptions using pagination
- **`ask_yes_no(prompt)`**: Interactive yes/no prompt utility
- **`unsubscribe_interactively(youtube, subscriptions, dry_run, yes_all)`**: Main loop for unsubscribing
- **`main()`**: Entry point with argument parsing

### Technical Details / Détails techniques

- Uses Google API Python client library
- OAuth 2.0 with browser-based authentication
- Handles pagination for large subscription lists
- Error handling for API failures and missing credentials
- Type hints for better code clarity

