# School Manager

Application Django de formation pour consulter les étudiants et les enseignants d'une école. Les étudiants et enseignants sont des données Python temporaires : la base de données et les modèles seront ajoutés dans la suite du cours.

## Prérequis

- Python 3.12 ou plus récent
- pip

## Installation sous Windows

Depuis le dossier `school_manager`, créez et activez un environnement virtuel PowerShell :

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloque l'activation, exécutez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis ouvrez un nouveau terminal. Vous pouvez aussi activer l'environnement depuis `cmd` avec `venv\Scripts\activate`.

## Lancer et tester

```powershell
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver
```

Ouvrez ensuite <http://127.0.0.1:8000/>.

## Pages disponibles

| Adresse | Contenu |
| --- | --- |
| `/` | Accueil et liens de navigation |
| `/students/` | Tableau des étudiants |
| `/students/1/` | Fiche de l'étudiant 1 |
| `/students/classe/L1/` | Étudiants de la classe L1 |
| `/teachers/` | Liste des enseignants |
| `/about/` | Présentation de l'application |

Une fiche d'étudiant inconnue, par exemple `/students/99/`, renvoie une vraie réponse HTTP 404.

## Réponses aux questions des tutoriels

### Tutoriel 1 — Django et première application

1. **Pourquoi un environnement virtuel ?** Il isole les dépendances d'un projet de celles des autres projets et évite les conflits de versions.
2. **Pourquoi installer Django dans le venv ?** Pour que le projet utilise sa propre version du framework, sans modifier l'installation Python globale.
3. **Qui envoie la requête ?** Le navigateur. **Qui la reçoit ?** Le serveur de développement Django. **Quel programme répond ?** Django, en exécutant la vue associée à l'URL. **Où voit-on la réponse ?** Dans le navigateur.
4. **Projet et application :** le projet contient la configuration générale du site ; une application regroupe une fonctionnalité métier, ici les étudiants.
5. **Rôle de `urls.py` :** associer les chemins demandés aux vues correspondantes.
6. **Rôle de `views.py` :** recevoir une requête, préparer les données et retourner une réponse HTTP.
7. **Pourquoi Git ?** Pour suivre l'historique des modifications, comparer les versions et revenir à un état antérieur.
8. **Django a besoin de Python** parce que Django est un framework écrit en Python et que les applications Django s'exécutent avec l'interpréteur Python.

### Tutoriel 2 — Templates et pages web

1. **`HttpResponse` et `render()` :** `HttpResponse` renvoie directement le contenu fourni ; `render()` combine un template, un contexte de données et la requête avant de renvoyer la réponse.
2. **Les arguments de `render()` :** `request` (la requête courante), le nom du template, puis un dictionnaire de données optionnel transmis au template.
3. **Pourquoi `students/templates/students/` ?** Le sous-dossier d'application évite les collisions de noms entre templates de plusieurs applications.
4. **`{{ ... }}` et `{% ... %}` :** les doubles accolades affichent une valeur ; les balises `{% ... %}` exécutent une instruction de template, par exemple une boucle, une condition ou un héritage.
5. **Pourquoi `{% url %}` ?** Les liens suivent automatiquement les routes nommées quand leur chemin change dans `urls.py`.
6. **`{% extends %}` et `{% block %}` :** une page hérite d'un gabarit commun et remplit les emplacements que celui-ci expose.
7. **Pourquoi séparer Python et HTML ?** Pour rendre les vues et les pages plus lisibles et faciliter leur évolution indépendamment.
8. **Une variable de contexte mal orthographiée** s'affiche vide par défaut ; le site ne plante pas, mais l'erreur de contenu peut passer inaperçue.
9. **Pourquoi une page 404 ?** Elle signale correctement que l'étudiant demandé n'existe pas, plutôt que d'afficher une fiche fictive.
