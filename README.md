# Vehicle Monitoring and License Plate Recognition System

Application Python de surveillance des véhicules et de reconnaissance des plaques d’immatriculation.

## Fonctionnalités

- Détection des plaques d’immatriculation.
- Reconnaissance des numéros de plaque.
- Enregistrement des détections en base de données.
- Consultation des détections récentes.
- Recherche par numéro de plaque.
- Affichage des statistiques.

## Technologies utilisées

- Python
- OpenCV
- SQL
- argparse

## Structure du projet

```text
VEHICLE_MONITORING_AND_LICENSE_PLATE_RECOGNITION_SYSTEM/
├── main.py
├── licence_recognition.py
├── database.py
├── database.sql
├── requirements.txt
└── README.md
```

## Installation

### 1. Ouvrir le dossier du projet

Ouvrir le projet dans Visual Studio Code.

### 2. Créer un environnement virtuel

```powershell
python -m venv .venv
```

### 3. Installer les dépendances

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Vérifier le nom du module

Si le fichier s’appelle `licence_recognition.py`, utiliser cette orthographe dans les imports de `main.py`.

### 5. Lancer l’application

```powershell
.venv\Scripts\python.exe main.py
```

Pour consulter les arguments disponibles :

```powershell
.venv\Scripts\python.exe main.py --help
```

## Fonctionnement général

1. Le programme initialise la base de données.
2. Le module de reconnaissance traite les images ou les images vidéo fournies.
3. Les plaques reconnues sont enregistrées.
4. L’utilisateur peut consulter les enregistrements et les statistiques.

## Applications possibles

- Gestion des entrées et sorties d’un parking.
- Suivi des véhicules dans une zone autorisée.
- Gestion des historiques de passage.

