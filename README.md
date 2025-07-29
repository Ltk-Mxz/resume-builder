# Resume Builder

Resume Builder est une application web Django permettant aux utilisateurs de créer, sauvegarder, éditer et télécharger des CV professionnels en ligne.

## Fonctionnalités

- Inscription et connexion sécurisées des utilisateurs
- Création de CV personnalisés (informations personnelles, compétences, formations, projets)
- Sauvegarde et gestion de plusieurs CV par utilisateur
- Édition et suppression de CV existants
- Aperçu et téléchargement du CV au format imprimable
- Interface moderne et responsive

## Prérequis

- Python 3.8+
- pip (gestionnaire de paquets Python)
- [Virtualenv](https://virtualenv.pypa.io/) (recommandé)
- [Django 5.x](https://www.djangoproject.com/)

## Installation

1. **Cloner le dépôt :**

   ```bash
   git clone https://github.com/Ltk-Mxz/resume-builder.git
   cd ResumeBuilder
   ```

2. **Créer et activer un environnement virtuel :**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

3. **Installer les dépendances :**

   ```bash
   pip install -r requirements.txt
   ```

   > Si le fichier `requirements.txt` n'existe pas, installez Django :

   ```bash
   pip install django
   ```

4. **Appliquer les migrations :**

   ```bash
   python manage.py migrate
   ```

5. **Créer un superutilisateur (optionnel, pour accéder à l'admin) :**

   ```bash
   python manage.py createsuperuser
   ```

## Lancer le serveur

```bash
python manage.py runserver
```

L'application sera accessible sur [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

## Structure du projet

```
ResumeBuilder/
├── ResumeApp/           # Application principale (modèles, vues, templates)
├── ResumeBuilder/       # Configuration du projet Django
├── manage.py            # Commande de gestion Django
├── requirements.txt     # Dépendances Python (à créer si besoin)
└── README.md            # Ce fichier
```

## Utilisation

- Rendez-vous sur la page d'accueil.
- Inscrivez-vous ou connectez-vous.
- Créez un nouveau CV en remplissant le formulaire.
- Ajoutez vos compétences, formations et projets.
- Sauvegardez, éditez ou supprimez vos CV à tout moment.
- Téléchargez votre CV au format imprimable.

## Auteurs: **[Ltk-Mxz]**
